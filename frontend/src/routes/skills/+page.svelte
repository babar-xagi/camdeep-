<script lang="ts">
	import { onMount } from 'svelte';
	import { apiGet } from '#lib/api';

	type Skill = { slug: string; name: string; short_description: string; icon: string | null };
	let skills = $state<Skill[]>([]);
	let error = $state('');

	onMount(async () => {
		try {
			skills = await apiGet<Skill[]>('/skills');
		} catch (err) {
			error = err instanceof Error ? err.message : 'Unable to load skills.';
		}
	});
</script>

<section class="page">
	<p class="eyebrow">Skills</p>
	<h1 class="mt-4 text-5xl md:text-6xl">The seven CAMDEEP skills</h1>
	<p class="lede">Each skill is taught as a one-month chapter with projects, worksheets, and trainer feedback.</p>
	{#if error}<p class="mt-8 text-red-700">{error}</p>{/if}
	<div class="mt-10 grid gap-5 md:grid-cols-2 xl:grid-cols-4">
		{#each skills as skill}
			<a href={`/skills/${skill.slug}`} class="card card-hover flex h-full flex-col p-6">
				<div class="icon-chip">{skill.icon}</div>
				<h2 class="mt-5 text-2xl">{skill.name}</h2>
				<p class="mt-2 text-navy/70">{skill.short_description}</p>
			</a>
		{/each}
	</div>
</section>
