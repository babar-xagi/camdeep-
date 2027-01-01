<script lang="ts">
	import { onMount } from 'svelte';
	import { page } from '$app/state';
	import { apiGet } from '#lib/api';

	type SkillDetail = {
		name: string;
		icon: string | null;
		description: string;
		learning_outcomes: string[];
		levels: { label: string; description: string; min_score: number; max_score: number }[];
		areas: { name: string; description: string | null }[];
		programs: { slug: string; name: string; target_grade: string }[];
	};

	let skill = $state<SkillDetail | null>(null);
	let error = $state('');

	onMount(async () => {
		try {
			skill = await apiGet<SkillDetail>(`/skills/${page.params.slug}`);
		} catch (err) {
			error = err instanceof Error ? err.message : 'Skill not found.';
		}
	});
</script>

<section class="page page-narrow">
	{#if error}
		<p class="text-red-700">{error}</p>
	{:else if !skill}
		<p>Loading skill...</p>
	{:else}
		<div class="icon-chip text-3xl">{skill.icon}</div>
		<h1 class="mt-5 text-5xl md:text-6xl">{skill.name}</h1>
		<p class="lede">{skill.description}</p>
		{#if skill.learning_outcomes.length}
			<h2 class="mt-12 text-3xl">Learning outcomes</h2>
			<ul class="mt-4 space-y-3">
				{#each skill.learning_outcomes as outcome}
					<li class="card px-5 py-4">{outcome}</li>
				{/each}
			</ul>
		{/if}
		{#if skill.areas.length}
			<h2 class="mt-12 text-3xl">Practice areas</h2>
			<div class="mt-4 grid gap-4 md:grid-cols-2">
				{#each skill.areas as area}
					<div class="card p-5">
						<p class="font-semibold">{area.name}</p>
						{#if area.description}<p class="mt-2 text-sm text-navy/70">{area.description}</p>{/if}
					</div>
				{/each}
			</div>
		{/if}
		<h2 class="mt-12 text-3xl">Proficiency levels</h2>
		<div class="mt-4 grid gap-4 md:grid-cols-2">
			{#each skill.levels as level}
				<div class="rounded-[1.5rem] bg-sand p-5">
					<p class="font-semibold">{level.label}</p>
					<p class="mt-2 text-sm text-navy/70">{level.description}</p>
					<p class="mt-3 text-xs font-bold uppercase tracking-[0.16em] text-navy/45">{level.min_score}-{level.max_score}</p>
				</div>
			{/each}
		</div>
		{#if skill.programs.length}
			<h2 class="mt-12 text-3xl">Related programs</h2>
			<div class="mt-4 space-y-3">
				{#each skill.programs as program}
					<a href={`/programs/${program.slug}`} class="card card-hover block p-5 font-semibold">
						{program.name} · Grade {program.target_grade}
					</a>
				{/each}
			</div>
		{/if}
	{/if}
</section>
