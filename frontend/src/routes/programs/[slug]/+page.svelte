<script lang="ts">
	import { onMount } from 'svelte';
	import { page } from '$app/state';
	import { apiGet } from '#lib/api';

	type ProgramDetail = {
		name: string;
		description: string;
		target_grade: string;
		duration_days: number;
		learning_outcomes: string[];
		skill: { name: string; slug: string };
		projects: {
			title: string;
			description: string;
			duration_days: number;
			objectives: string[];
			modules: { title: string; content: string }[];
		}[];
	};

	let program = $state<ProgramDetail | null>(null);
	let error = $state('');

	onMount(async () => {
		try {
			program = await apiGet<ProgramDetail>(`/programs/${page.params.slug}`);
		} catch (err) {
			error = err instanceof Error ? err.message : 'Program not found.';
		}
	});
</script>

<section class="page page-narrow">
	{#if error}
		<p class="text-red-700">{error}</p>
	{:else if !program}
		<p>Loading program...</p>
	{:else}
		<p class="eyebrow">{program.skill.name} · Grade {program.target_grade}</p>
		<h1 class="mt-4 text-5xl md:text-6xl">{program.name}</h1>
		<p class="lede">{program.description}</p>
		<p class="mt-3 text-sm font-semibold text-navy/45">{program.duration_days} days</p>
		{#if program.learning_outcomes.length}
			<h2 class="mt-12 text-3xl">Learning outcomes</h2>
			<ul class="mt-4 space-y-3">
				{#each program.learning_outcomes as outcome}
					<li class="card px-5 py-4">{outcome}</li>
				{/each}
			</ul>
		{/if}
		{#each program.projects as project}
			<div class="mt-8 rounded-[1.7rem] bg-sand p-6">
				<h2 class="text-2xl">{project.title}</h2>
				<p class="mt-2 text-navy/75">{project.description}</p>
				<ul class="mt-4 list-disc space-y-1 pl-5">
					{#each project.objectives as objective}<li>{objective}</li>{/each}
				</ul>
				<div class="mt-5 space-y-3">
					{#each project.modules as module}
						<div class="card p-4">
							<p class="font-semibold">{module.title}</p>
							<p class="text-sm text-navy/70">{module.content}</p>
						</div>
					{/each}
				</div>
			</div>
		{/each}
	{/if}
</section>
